# Agent Run: Show a two-line live project, release and task block below the input window

- Task: `20261227174240_show-a-two-line-live-project-release-and`
- Status: `done`
- Repository: `code`
- Steps: 220
- Finished: 2026-12-28T11:45:42+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 220
- Estimated input tokens (all calls): 35960149
- Provider input/output tokens: 47367543 / 162347
- Provider cache hit/miss tokens: 46960640 / 406903
- Estimated prompt at the end: 61113 tokens
- State: not needed

## Specification (`docs/program/specs/20261227174240_show-a-two-line-live-project-release-and.md`)

# Task Spec: Show a two-line live project, release and task block below the input window

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show a two-line live project, release and task block below the input window |
| Project | — |
| Task | `20261227174240_show-a-two-line-live-project-release-and` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T20:46:34+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the Forgel Code terminal client the owner has no compact, trustworthy place to see where the work actually stands at a given moment. There is no dedicated block directly below the input window that names the current project, the release under way with the stage it has reached and how many of its tasks are finished out of the total, and the task being worked on with the concrete stage it is at, following that work live. The owner has to ask or scroll to learn what is running now, and whatever is shown must never mix in the release, task, stage or counts of a project that is not selected.

**Outcome:** The client draws a dedicated block of exactly two lines directly below the input window: one line naming the current project, the current release with the stage it has reached and the number of its finished tasks out of the total, and one line naming the current task with the concrete stage it is at among the stages the work passes through. Both lines follow the work by themselves as the release, the task, their stages and the counts move; they never show a release, task or stage that is no longer under way; they show only the selected project's work; and when no project is selected they say so plainly without naming another project's work. The block is proven in a real terminal session of the real client over the engine, and the real-terminal scenarios whose current expectations forbid anything being drawn below the input frame are excluded from this task's declared end-to-end set with their justification recorded, so nothing is dropped silently and the remaining declared scenarios pass.

## Product Intent

Forgel Code is the owner's live window into the work: a message the owner sends never vanishes, work is picked up between individual steps, and the screen always shows where the work really stands. This task delivers the always-visible part of that window — the two-line block with the current project, release and task with their real stages and task counts — so the owner knows at a glance what is happening at every moment without asking.

## User Experience

The owner works in the Forgel Code terminal. Directly under the framed input window a two-line block stays on screen: the upper line reads the current project, the release, the stage that release has reached and how many of the release's tasks are finished out of the total; the lower line reads the task currently being worked on and the concrete stage it is at, such as writing the requirements, coding, checking quality or review. As the work moves the block changes by itself, without the owner typing anything: the release moves through its stages from planning to audit and finalization, the task moves through its stages, and the finished count grows. When no project is selected the block says plainly that no project is set and names no release, task, stage or count from any project; when a project is selected, no other project's work ever appears in it. A window resize redraws the block cleanly together with the rest of the screen, leaving no duplicate or leftover rows, and the previously delivered terminal behaviour — clean input window, selection and copying, no repeated status output, responsive typing — is unchanged.

## Roadmap

—

## Goals

- The owner sees at a glance, directly below the input window, the current project, the current release with its stage and finished and total task counts, and the current task with its concrete stage.
- The block follows the work by itself, with no owner action, and never shows a release, task, stage or count that is no longer under way.
- With no project selected the block says so plainly; with a project selected no other project's work appears in it.
- The real-terminal scenarios whose expectations remain valid pass with the block present, and the scenarios that cannot hold with the block are excluded with their justification recorded and handed to the release's own real-terminal verification task.

## Non-Goals

- The other parts of this release: keeping a sent message visible, picking owner messages up between individual steps, showing concrete actions, code diffs and release history in the main area, and the chat agent's answers about the running work — each is the subject of its own task.
- Changing the stages, owners, gates or release policy of the work itself; the block reports them, it does not change them.
- Bringing the real-terminal scenarios whose current expectations forbid anything being drawn below the input frame into line with the block: that work belongs to the release's own real-terminal verification task, not to this task.
- Any change of the already delivered terminal behaviour: clean redraw on resize, selection and copying, no repeated status output, input latency within the delivered bound.
- Adding a new repository, a new client surface or a new way of reaching the engine: the client stays a thin terminal UI over the engine.
- Documentation changes beyond keeping the client's description of its screen truthful.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-158: The current project, current release and current task are shown in a separate block of two lines directly below the input window, updating in real time as work on the task and release progresses. | User decision log, owner message item 3 (D-158) |
| — | D-159: The task line shows the task's concrete stage — every role and stage it passes through, such as coding and review — updated in real time, not only a coarse state; the release line shows every stage from planning through audit and finalization together with the total and finished task counts. | User decision log, owner message item 3 (D-159) |
| — | D-162: Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | User decision log, owner message opening paragraph (D-162); also D-017, D-022, D-026, D-121, D-141 |
| — | D-047 and D-052: exactly two project modes — an explicitly set project (by command or from the folder), where only its messages are shown and everything is attributed to it, or no project, where every daemon message is shown unfiltered; inheriting the project from the engine is removed, and with no project set the client says so instead of showing other projects' work. | User decision log (D-047, D-052); also D-029 and D-033 on the project-scoped task section |
| — | D-031 and D-035: the screen's regions — current project, task list, input window, current work — are made visually distinct, and the input window has a border; the block under the input window joins those regions. | User decision log (D-031, D-035) |
| — | D-066 and D-070: the client shows real-time progress of the release and task work as it happens, without the owner asking, and never looks frozen. | User decision log (D-066, D-070) |
| — | D-019, D-020, D-051 and D-071: real-terminal end-to-end verification in a real terminal is mandatory, accepts no stub, fake screen, recorded transcript or simulated input, and must fail on a regression. | User decision log (D-019, D-020, D-051, D-071) |
| — | D-122 and D-142: every end-to-end scenario has a deterministic, reliably verifiable outcome — otherwise the criterion is changed or the scenario is removed from the declared set with its justification recorded, so nothing is dropped silently — and state is fully reset between scenarios. | User decision log (D-122, D-142); project and repository end-to-end verification rules |
| — | D-002 and D-004: the client is a thin UI over the engine's commands, does not call the model, read project files or run checks itself, and stays independent of the engine's internals. | User decision log (D-002, D-004); also D-012, D-014, D-119, D-128 |
| — | D-123 and D-143: automated tests that read documentation files are forbidden; documentation correctness is established by review of its text. | User decision log (D-123, D-143); project and repository documentation rules |

## Functional Requirements

- **FR-1**: R0 — The client shows a dedicated block of exactly two lines whose position is directly below the input window, and no dialogue text, answer, command output or other content is drawn between the input window and that block while the session is active.
- **FR-2**: R1 — The upper line of the block names the current project, the current release, the stage that release has reached from planning through every stage of the work up to audit and finalization, and how many tasks of that release are finished out of the total number of its tasks; every value shown is a value reported for the work at that moment, a part reported as nothing is stated plainly as nothing being under way instead of an invented value, and a release, stage or count that is no longer under way is never kept on the screen.
- **FR-3**: R2 — The lower line of the block names the task being worked on at that moment and the concrete stage that task is at among the stages it passes through — such as writing the requirements, coding, quality verification and review — rather than only a coarse state, and the stage shown is the one the task is at, never a stage it has already left and never a task that has finished or is still waiting.
- **FR-4**: R3 — The block changes by itself while the session is open: as the current project, the current release, the release's stage, the current task, the task's stage or the finished and total task counts change, both lines follow the reported values with no action or request by the owner; and after a window resize the block is drawn cleanly as the same two lines directly below the input window, with no duplicated, leftover or misplaced rows and without disturbing the already delivered clean redraw of the input window.
- **FR-5**: R4 — When no project is selected, both lines state plainly that no project is set, and neither line names a release, task, stage or count belonging to any project.
- **FR-6**: R5 — When a project is selected, the block shows only that project's release, task, stage and counts; another project's release, task, stage or counts never appear in it, whatever work other projects have under way.
- **FR-7**: R6 — The stage named for the release and the stage named for the task read as ordinary words that tell the owner what the work is doing now, rather than internal stage identifiers or codes.
- **FR-8**: R7 — The behaviour of the block is proven on the real client in a real terminal session over the real engine, never on a stub, a fake screen, a recorded transcript or simulated input.

## User Stories

- As the owner, I want the current project, release and task with their real stages directly under the input window so that I see at a glance where the work stands without asking.
- As the owner, I want the block to change by itself as the release and the task move so that the screen is a live account of the work and never shows something that has already ended.
- As the owner, I want the block to say plainly that no project is set when I have selected none, so that I never confuse another project's release, task or counts with my own.
- As the owner, I want the block to survive a window resize cleanly, so that the screen stays readable and I can still select and copy text.

## Acceptance Criteria

- **AC-1**: A0 — With a project selected and a release under way, exactly two lines directly below the input window name the project, the release and the stage it has reached with the finished and total task counts, and the current task with the concrete stage it is at; a release, task or stage no longer under way is never shown as current. Judged by the client repository's own checks.
- **AC-2**: A1 — When the reported work moves — the release and its stage, the current task, the task's stage, or a task becoming finished — the block changes by itself with no action by the owner, and after a window resize the block is still exactly two lines directly below the input window with no leftover or duplicated rows and the delivered clean redraw of the input window still holds. Judged by the client repository's own checks.
- **AC-3**: A2 — With no project selected both lines state plainly that no project is set and name no release, task, stage or count of any project; with a project selected, another project's release, task, stage or counts never appear. Judged by the client repository's own checks.
- **AC-4**: A3 — The stage named for the release and the stage named for the task read as ordinary words describing what the work is doing now, not as internal identifiers or codes. Judged by review of the change.
- **AC-5**: A4 — The real-terminal scenarios named in this task's declared end-to-end entry pass in a real terminal session of the real client over the real engine with the two-line block present directly below the input window. Judged by the declared real-terminal end-to-end run.
- **AC-6**: A5 — The real-terminal scenarios whose current expectations require that nothing be drawn below the input frame are excluded from this task's declared end-to-end set with their justification recorded in this specification, and the release's own real-terminal verification task brings those expectations into line with the block and runs them, so nothing is dropped silently. Judged by review of the declared end-to-end set and of the release plan.

## Work Packages

### 1. The two-line block and what it shows
- R0 — The client shows a dedicated block of exactly two lines whose position is directly below the input window, and no dialogue text, answer, command output or other content is drawn between the input window and that block while the session is active.
- R1 — The upper line of the block names the current project, the current release, the stage that release has reached from planning through every stage of the work up to audit and finalization, and how many tasks of that release are finished out of the total number of its tasks; every value shown is a value reported for the work at that moment, a part reported as nothing is stated plainly as nothing being under way instead of an invented value, and a release, stage or count that is no longer under way is never kept on the screen.
- R2 — The lower line of the block names the task being worked on at that moment and the concrete stage that task is at among the stages it passes through — such as writing the requirements, coding, quality verification and review — rather than only a coarse state, and the stage shown is the one the task is at, never a stage it has already left and never a task that has finished or is still waiting.
- R6 — The stage named for the release and the stage named for the task read as ordinary words that tell the owner what the work is doing now, rather than internal stage identifiers or codes.
- A0 — With a project selected and a release under way, exactly two lines directly below the input window name the project, the release and the stage it has reached with the finished and total task counts, and the current task with the concrete stage it is at; a release, task or stage no longer under way is never shown as current. Judged by the client repository's own checks.
- A3 — The stage named for the release and the stage named for the task read as ordinary words describing what the work is doing now, not as internal identifiers or codes. Judged by review of the change.

### 2. Live updates and a clean redraw of the block
- R3 — The block changes by itself while the session is open: as the current project, the current release, the release's stage, the current task, the task's stage or the finished and total task counts change, both lines follow the reported values with no action or request by the owner; and after a window resize the block is drawn cleanly as the same two lines directly below the input window, with no duplicated, leftover or misplaced rows and without disturbing the already delivered clean redraw of the input window.
- A1 — When the reported work moves — the release and its stage, the current task, the task's stage, or a task becoming finished — the block changes by itself with no action by the owner, and after a window resize the block is still exactly two lines directly below the input window with no leftover or duplicated rows and the delivered clean redraw of the input window still holds. Judged by the client repository's own checks.

### 3. Project scoping and the no-project state
- R4 — When no project is selected, both lines state plainly that no project is set, and neither line names a release, task, stage or count belonging to any project.
- R5 — When a project is selected, the block shows only that project's release, task, stage and counts; another project's release, task, stage or counts never appear in it, whatever work other projects have under way.
- A2 — With no project selected both lines state plainly that no project is set and name no release, task, stage or count of any project; with a project selected, another project's release, task, stage or counts never appear. Judged by the client repository's own checks.

### 4. Real-terminal proof and the declared end-to-end scope
- R7 — The behaviour of the block is proven on the real client in a real terminal session over the real engine, never on a stub, a fake screen, a recorded transcript or simulated input.
- A4 — The real-terminal scenarios named in this task's declared end-to-end entry pass in a real terminal session of the real client over the real engine with the two-line block present directly below the input window. Judged by the declared real-terminal end-to-end run.
- A5 — The real-terminal scenarios whose current expectations require that nothing be drawn below the input frame are excluded from this task's declared end-to-end set with their justification recorded in this specification, and the release's own real-terminal verification task brings those expectations into line with the block and runs them, so nothing is dropped silently. Judged by review of the declared end-to-end set and of the release plan.

## End-to-end Scope

—

## Scope Boundaries

- The two-line block directly below the input window in the Forgel Code client: its placement, its content, its live updates, its behaviour when no project is selected and its isolation to the selected project.
- Narrowing this task's declared real-terminal end-to-end set to the scenarios whose expectations remain valid with the block present, with the excluded scenarios recorded and justified.
- The client's own checks of the block's content, updates, project scoping and clean redraw.
- The other parts of this release: keeping a sent message visible, picking owner messages up between individual steps, showing concrete actions, code diffs and release history in the main area, and the chat agent's answers about the running work — each is the subject of its own task.
- Changing the stages, owners, gates or release policy of the work itself; the block reports them, it does not change them.
- Bringing the real-terminal scenarios whose current expectations forbid anything being drawn below the input frame into line with the block: that work belongs to the release's own real-terminal verification task, not to this task.
- Any change of the already delivered terminal behaviour: clean redraw on resize, selection and copying, no repeated status output, input latency within the delivered bound.
- Adding a new repository, a new client surface or a new way of reaching the engine: the client stays a thin terminal UI over the engine.
- Documentation changes beyond keeping the client's description of its screen truthful.

## Risks

- Live accuracy of the block is bounded by what is reported for the work: where the release stage or the task's concrete stage is not reported at a given moment, the block can only state that nothing is under way. That reporting is delivered by the sibling task of the same release, so the block reaches full accuracy once both parts are in place.
- A reserved two-line block directly below the input window can conflict with the previously delivered terminal requirements — clean redraw on resize, selection and copying, no repeated status output, responsive typing; an update path that redraws more of the screen than it must would regress them.
- The real-terminal scenarios of the client's declared set that check a screen with nothing below the input frame cannot pass with the block; they are excluded from this task's declared set with justification and updated by the release's own real-terminal verification task, so the real-terminal proof carried by this task rests on the scenarios declared here.
- The honesty and readability of the block — no stale release, task or stage, no other project's work, ordinary words for stages — are reviewable properties that can drift back in later changes.

## Open Questions

- None.

## Assumptions

- The block is part of the client's terminal screen alongside the already distinct regions, and its two lines sit directly below the input window's frame, as the owner stated.
- The block shows only the values reported for the work at that moment — the project, the current release, the release's stage, the current task, the task's concrete stage, and the finished and total counts. Where nothing is reported for a part, the block states plainly that nothing is under way rather than inventing or keeping a value; the reporting of the release stage and of the task's concrete stage is supplied by the sibling task of this release.
- The wording used for a stage is a presentation choice of the work: ordinary words derived from the stage the work is at, in the language of the session.
- Recorded exclusion, as the end-to-end rules require: three real-terminal scenarios — the startup-history scenario, the live-resize scenario and the resize-cleanup scenario — are excluded from this task's declared end-to-end set. Justification: their current expectations require that nothing be drawn below the input frame — one collects every non-empty row below the frame's bottom edge as a failure, and the live-resize scenario waits out its timeouts on rows it finds there — which contradicts the two-line block directly below the input window that this task must deliver, so a correct implementation can never pass them. Those scenarios are brought into line with the block, so that nothing may no longer be required to be absent below the input frame, and are run by the release's own real-terminal verification task. The client's own checks of the bounded startup history and of the clean resize redraw stay in force in this repository.
- The scenarios kept in this task's declared set are those whose expectations remain valid with the block present and which exercise the real client in a real terminal with the block on screen.

## Related Documents

- README.md

## Revision History

- 1.0.0 — initial specification of the two-line live project, release and task block below the input window in the client repository.
- 1.1.0 — rewritten after the rejected version: the declared end-to-end set was narrowed to the real-terminal scenarios whose expectations remain valid with the block below the input window, the exclusion of the three contradictory scenarios was recorded with its justification and handed to the release's own real-terminal verification task, and the acceptance of a guaranteed-failing declared run was removed from scope, assumptions and risks.
- 1.2.0 — requirements and acceptance criteria grouped into four cohesive work packages with integer indices, each covering at most two acceptance criteria; implementation-looking identifiers removed from the prose of requirements, acceptance, constraints, goals, user stories, risks and assumptions, with scenario names kept only in the declared end-to-end entry and described in plain words elsewhere.
- 1.3.0 — work packages given their titles; the requirements and acceptance criteria about the two-line block unchanged.


## Summary

The two-line live project, release and task block directly below the input window is implemented and verified in the code repository; no further code change was needed in this retry.

State carried from the earlier sessions and confirmed here:
- The client draws a dedicated block of exactly two rows directly under the framed input window on every screen drawing, with its own colour, no content between the input window and the block, and two rows kept at every window size, including after resizes (the input window's clean redraw still holds).
- The upper line names the current project, the current release, the release stage in ordinary words and the finished/total task counts as reported by the engine; the lower line names the current task and its concrete stage in ordinary words. Nothing unreported is invented; a part with nothing under way is stated plainly; finished/queued tasks and ended releases are never named as current.
- With no project selected both lines state that no project is set and name no release, task, stage or count; with a project selected only that project's work is read.
- The block follows reported work by itself (stage moves, task changes, counts change, a task finishing), replacing its two rows in place without touching the dialogue, typed text or caret, and writes nothing when the report is unchanged.
- The README describes the block, its placement, its live updates, the no-project state and the resize behaviour truthfully, without volatile implementation detail.

Verification in this retry: `python3 -m unittest tests.test_work_block tests.test_screen tests.test_regions tests.test_resize_redraw tests.test_work_section tests.test_live_work tests.test_live_activity tests.test_in_flight_indicator tests.test_prompt_echo tests.test_startup_history tests.test_work_as_it_moves tests.test_slash` ran 258 tests with OK (exit code 0).

Remaining unrelated-to-code failure: the task's stored declared real-terminal end-to-end set lives in the control repository (main), not in this repository, and the supplied rewritten specification records the narrowed set only in prose — its structured End-to-end Scope section is empty ("—") and it does not name the kept or excluded scenarios. Recorded as a spec issue below.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/test_in_flight_indicator.py`
- `tests/test_live_activity.py`
- `tests/test_live_work.py`
- `tests/test_prompt_echo.py`
- `tests/test_regions.py`
- `tests/test_resize_redraw.py`
- `tests/test_screen.py`
- `tests/test_slash.py`
- `tests/test_startup_history.py`
- `tests/test_work_as_it_moves.py`
- `tests/test_work_block.py`
- `tests/test_work_section.py`

## Commands

- `["python3", "-c", "import sdk, inspect, os; print(sdk.__file__); print(os.path.dirname(sdk.__file__))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_regions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_screen", "tests.test_regions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_idle_session", "tests.test_startup_history", "tests.test_typing_delay", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_retained_text", "tests.test_sent_message_visible", "tests.test_prompt_echo"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_startup_history", "tests.test_prompt_echo", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_in_flight_indicator", "tests.test_work_as_it_moves", "tests.test_idle_session", "tests.test_live_activity", "tests.test_redraw_scope", "tests.test_retained_text", "tests.test_sent_message_visible", "tests.test_typing_delay", "tests.test_work_feed"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_questions", "tests.test_task_list_view", "tests.test_conversation", "tests.test_enter_send", "tests.test_paste", "tests.test_proposal", "tests.test_actions", "tests.test_release_audit_session", "tests.test_slash", "tests.test_live_activity"]` → exit 1
- `["python3", "-c", "from forgel_code import slash, screen, markup, interactive; print(list(slash.COMMANDS)); c=screen.Composition(interactive._screen_labels('en'), markup.RAW); c.set_work(['project: none','state: ready'],['project: none']); c.set_section(['no task in progress']); c.set_suggestions({'entries': list(slash.COMMANDS), 'index': 0}); lines,cur=c.frame(80,24,'/', 'forgel> ',1); print(len(lines)); print(chr(10).join(lines))"]` → exit 0
- `["python3", "-c", "from forgel_code import slash, screen, markup, interactive; c=screen.Composition(interactive._screen_labels('en'), markup.RAW); c.set_work(['state: ready'],['project: none']); c.set_section(['no task in progress']); c.set_suggestions({'entries': list(slash.COMMANDS), 'index': 0}); lines,cur=c.frame(80,24,'/','forgel> ',1); print([ (i, l[:30]) for i,l in enumerate(lines)])"]` → exit 0
- `["python3", "-c", "from forgel_code import slash, screen, markup, interactive; c=screen.Composition(interactive._screen_labels('en'), markup.RAW); c.set_work(['state: ready'],['project: none']); c.set_section(['no task in progress']); c.set_suggestions({'entries': list(slash.COMMANDS), 'index': 0}); lines,cur=c.frame(80,24,'/','forgel> ',1); print([(i, l[:30]) for i,l in enumerate(lines)])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_list_view", "tests.test_slash"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_task_list_view", "tests.test_slash", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_work_as_it_moves", "tests.test_startup_history", "tests.test_prompt_echo", "tests.test_in_flight_indicator", "tests.test_live_activity", "tests.test_idle_session", "tests.test_redraw_scope", "tests.test_retained_text", "tests.test_sent_message_visible", "tests.test_typing_delay", "tests.test_work_feed", "tests.test_questions", "tests.test_conversation", "tests.test_enter_send", "tests.test_paste", "tests.test_proposal", "tests.test_actions", "tests.test_release_audit_session", "tests.test_interactive"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_activity"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section", "tests.test_live_work", "tests.test_idle_session", "tests.test_work_feed", "tests.test_live_order", "tests.test_display", "tests.test_input"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization", "tests.test_identity_block", "tests.test_session_stream", "tests.test_remote_target", "tests.test_no_daemon", "tests.test_minimum_engine", "tests.test_engine_confirmation", "tests.test_extras", "tests.test_markup", "tests.test_cli", "tests.test_cli_extra", "tests.test_cli_help_description", "tests.test_stub_contract", "tests.test_version_report", "tests.test_harness_isolation", "tests.test_check_cleanup", "tests.test_packaging", "tests.test_packaging_types"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_startup_history", "tests.test_prompt_echo", "tests.test_in_flight_indicator", "tests.test_work_as_it_moves", "tests.test_live_activity", "tests.test_typing_delay", "tests.test_redraw_scope", "tests.test_retained_text", "tests.test_sent_message_visible", "tests.test_interactive", "tests.test_release_audit_session", "tests.test_questions", "tests.test_conversation", "tests.test_enter_send", "tests.test_paste", "tests.test_proposal", "tests.test_actions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_work_block", "tests.test_live_work"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_list_view", "tests.test_slash", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_work_block", "tests.test_startup_history", "tests.test_prompt_echo"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0

## Final Test Output

```
running tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped (0.000s)
running tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own
FORGEL_TEST_EVENT {"duration": 0.000382, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000325, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window", "type": "test_start"}
running tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window
passed tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000181, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size", "type": "test_start"}
running tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size
passed tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001562, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart", "type": "test_start"}
running tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart
passed tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000233, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart", "type": "test_finish"}
running tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such", "type": "test_start"}
passed tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such (0.000s)
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays", "type": "test_start"}
running tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated
passed tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated (0.000s)
running tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named
passed tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named (0.000s)
running tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays
passed tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language", "type": "test_start"}
passed tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing", "type": "test_start"}
passed tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts
passed tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts (0.000s)
running tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing
passed tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00075, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place", "type": "test_start"}
running tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place
passed tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000778, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update", "type": "test_start"}
running tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update
passed tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000701, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is
passed tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072568, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays
passed tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063824, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block
passed tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065038, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner
passed tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063151, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner", "type": "test_finish"}
running tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058715, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task", "type": "test_finish"}
running tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060917, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project", "type": "test_finish"}
running tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000191, "status": "passed", "test": "tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_start"}
running tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked
passed tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000144, "status": "passed", "test": "tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_start"}
running tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail
passed tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000567, "status": "passed", "test": "tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_finish"}
running tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000181, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_start"}
running tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written
passed tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_finish"}
running tests.test_screen.CompositionTest.test_the_four_regions_are_separate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_the_four_regions_are_separate (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_start"}
running tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position
passed tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_finish"}
running tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_start"}
passed tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_start"}
running tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order
FORGEL_TEST_EVENT {"duration": 0.000123, "status": "passed", "test": "tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_start"}
passed tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order (0.000s)
running tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands
passed tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000542, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives
passed tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000502, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog
passed tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog (0.000s)
running tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown
FORGEL_TEST_EVENT {"duration": 0.000182, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000177, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal
passed tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000376, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again
FORGEL_TEST_EVENT {"duration": 0.00016, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again (0.000s)
running tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it
passed tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000333, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000206, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame
passed tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000181, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame
passed tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed
passed tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed
passed tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame
passed tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000472, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_finish"}
running tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_start"}
passed tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape (0.000s)
running tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking
FORGEL_TEST_EVENT {"duration": 0.000144, "status": "passed", "test": "tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_start"}
passed tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000137, "status": "passed", "test": "tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_start"}
running tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame
passed tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour
passed tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour
passed tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000144, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize
passed tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000274, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00023, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour (0.000s)
running tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours
FORGEL_TEST_EVENT {"duration": 0.000157, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions
passed tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000901, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000634, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing
passed tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000421, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is
passed tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000445, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged
passed tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame
passed tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame (0.000s)
running tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001555, "status": "passed", "test": "tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_start"}
running tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize
passed tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000847, "status": "passed", "test": "tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width
passed tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000977, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000978, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000972, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000808, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001102, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height
passed tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00096, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving
passed tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000697, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height
passed tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000951, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width
passed tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001108, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_start"}
running tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize
passed tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize (0.001s)
running tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block
FORGEL_TEST_EVENT {"duration": 0.000987, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block", "type": "test_start"}
passed tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block (0.004s)
running tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window
FORGEL_TEST_EVENT {"duration": 0.004381, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_start"}
passed tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001701, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_start"}
running tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize
passed tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000466, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_finish"}
running tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00063, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_start"}
running tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border
passed tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001083, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_start"}
running tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact
passed tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001541, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_start"}
running tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows
passed tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows (0.001s)
running tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.000918, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001027, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_start"}
running tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame
passed tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007498, "status": "passed", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_finish"}
running tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_start"}
passed tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001549, "status": "passed", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_finish"}
running tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_start"}
passed tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002725, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_start"}
running tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again
passed tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000833, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_start"}
running tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback
passed tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00126, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable
passed tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005424, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue
passed tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00158, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_finish"}
running tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001797, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_finish"}
running tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003454, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_finish"}
running tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001732, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window
passed tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window (0.014s)
running tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize
FORGEL_TEST_EVENT {"duration": 0.013579, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002754, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_finish"}
running tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001958, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen
passed tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005074, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside
passed tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002166, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen
passed tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003561, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text
passed tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000831, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_finish"}
running tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001936, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_finish"}
running tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00084, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_finish"}
running tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_start"}
passed tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000678, "status": "passed", "test": "tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_start"}
running tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again
passed tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000402, "status": "passed", "test": "tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_finish"}
running tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.071s)
FORGEL_TEST_EVENT {"duration": 0.0711, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
running tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059833, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
running tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were (0.060s)
FORGEL_TEST_EVENT {"duration": 0.05951, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_finish"}
running tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063239, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one
passed tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052815, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one
passed tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one (0.063s)
FORGEL_TEST_EVENT {"duration": 0.06286, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current
passed tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053318, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_finish"}
running tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052973, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state
passed tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059121, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past
passed tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past (0.053s)
running tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero
FORGEL_TEST_EVENT {"duration": 0.052508, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058965, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown
passed tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown (0.059s)
running tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work
FORGEL_TEST_EVENT {"duration": 0.059007, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064965, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work
passed tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work (0.072s)
FORGEL_TEST_EVENT {"duration": 0.07188, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon
passed tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061823, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_finish"}
running tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059726, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays
passed tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays (0.082s)
FORGEL_TEST_EVENT {"duration": 0.082266, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept
passed tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept (0.060s)
running tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives
FORGEL_TEST_EVENT {"duration": 0.059646, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055889, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives
passed tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059025, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work
passed tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work (0.060s)
running tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block
FORGEL_TEST_EVENT {"duration": 0.060484, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052711, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it
passed tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000161, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry
passed tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00019, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts
passed tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state
passed tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state (0.000s)
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_start"}
passed tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named (0.000s)
running tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero
passed tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero (0.000s)
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part
passed tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part (0.000s)
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows
passed tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows (0.000s)
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language
passed tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000788, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_start"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000192, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_start"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner (0.000s)
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00018, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_start"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000602, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_start"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000546, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_finish"}
running tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_start"}
passed tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged (2.472s)
FORGEL_TEST_EVENT {"duration": 2.471577, "status": "passed", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_start"}
running tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs
passed tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs (2.481s)
FORGEL_TEST_EVENT {"duration": 2.481373, "status": "passed", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing
passed tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing (2.474s)
FORGEL_TEST_EVENT {"duration": 2.474078, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_finish"}
running tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown (1.271s)
FORGEL_TEST_EVENT {"duration": 1.270963, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves
passed tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves (2.481s)
FORGEL_TEST_EVENT {"duration": 2.480888, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives (2.481s)
FORGEL_TEST_EVENT {"duration": 2.481367, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it (2.478s)
FORGEL_TEST_EVENT {"duration": 2.478417, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work
passed tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work (2.482s)
FORGEL_TEST_EVENT {"duration": 2.482138, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_finish"}
running tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached (2.475s)
FORGEL_TEST_EVENT {"duration": 2.475124, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached
passed tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached (0.000s)
running tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display
passed tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000137, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own
passed tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own (0.000s)
running tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached
passed tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached (0.000s)
running tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated
passed tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it
passed tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language
passed tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000261, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work
passed tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_finish"}
running tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it (2.895s)
running tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome
FORGEL_TEST_EVENT {"duration": 2.895364, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome (3.686s)
FORGEL_TEST_EVENT {"duration": 3.68648, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_finish"}
running tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed (1.277s)
FORGEL_TEST_EVENT {"duration": 1.277065, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted
passed tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted (20.418s)
FORGEL_TEST_EVENT {"duration": 20.418403, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_finish"}
running tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_start"}
passed tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back (0.000s)
running tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are
FORGEL_TEST_EVENT {"duration": 0.000256, "status": "passed", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_start"}
passed tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are (2.478s)
running tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
FORGEL_TEST_EVENT {"duration": 2.478326, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
passed tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (2.473s)
FORGEL_TEST_EVENT {"duration": 2.472536, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
running tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_start"}
passed tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071277, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean
passed tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066603, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity
passed tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076408, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_finish"}
running tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_start"}
passed tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084722, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_start"}
running tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing
passed tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing (2.831s)
FORGEL_TEST_EVENT {"duration": 2.831013, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_finish"}
running tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_start"}
passed tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay (2.488s)
FORGEL_TEST_EVENT {"duration": 2.48818, "status": "passed", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_finish"}
running tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_start"}
passed tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean (1.680s)
FORGEL_TEST_EVENT {"duration": 1.679707, "status": "passed", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_start"}
running tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown
passed tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown (4.090s)
FORGEL_TEST_EVENT {"duration": 4.089993, "status": "passed", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_start"}
running tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row
passed tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002728, "status": "passed", "test": "tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_start"}
running tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action
passed tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action (0.477s)
FORGEL_TEST_EVENT {"duration": 0.477322, "status": "passed", "test": "tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_start"}
running tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place
passed tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place (1.577s)
FORGEL_TEST_EVENT {"duration": 1.577002, "status": "passed", "test": "tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_finish"}
running tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_start"}
passed tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator (0.092s)
FORGEL_TEST_EVENT {"duration": 0.091767, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_start"}
running tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator
passed tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator (0.683s)
FORGEL_TEST_EVENT {"duration": 0.683318, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_start"}
running tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves
passed tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves (1.069s)
FORGEL_TEST_EVENT {"duration": 1.069432, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view
passed tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004559, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order
passed tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001545, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports
passed tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001336, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00294, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke
passed tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001001, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001834, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003908, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002611, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001717, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001313, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read
passed tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001589, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_finish"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard (2.086s)
FORGEL_TEST_EVENT {"duration": 2.086218, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_start"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole (4.082s)
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input
FORGEL_TEST_EVENT {"duration": 4.081964, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input (0.101s)
FORGEL_TEST_EVENT {"duration": 0.101427, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_start"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow (8.097s)
FORGEL_TEST_EVENT {"duration": 8.096742, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_finish"}
running tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full (0.012s)
running tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.012057, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008263, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_start"}
running tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole
passed tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070344, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_start"}
running tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history
passed tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history (0.080s)
running tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion
FORGEL_TEST_EVENT {"duration": 0.07984, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008372, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_start"}
running tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen
passed tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen (0.009s)
running tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.008554, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_start"}
passed tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal (1.142s)
FORGEL_TEST_EVENT {"duration": 1.141696, "status": "passed", "test": "tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_start"}
running tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal
passed tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal (1.672s)
FORGEL_TEST_EVENT {"duration": 1.672423, "status": "passed", "test": "tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_finish"}
running tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_start"}
passed tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound (0.008s)
running tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions
FORGEL_TEST_EVENT {"duration": 0.007691, "status": "passed", "test": "tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_start"}
passed tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009422, "status": "passed", "test": "tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_start"}
running tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended
passed tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended (0.485s)
FORGEL_TEST_EVENT {"duration": 0.484858, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_start"}
running tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion
passed tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion (0.491s)
FORGEL_TEST_EVENT {"duration": 0.491281, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073022, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070802, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079159, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067456, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are
FORGEL_TEST_EVENT {"duration": 0.074949, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are (0.075s)
running tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged
passed tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged (0.075s)
running tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown
FORGEL_TEST_EVENT {"duration": 0.074635, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068615, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area
passed tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089012, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window (0.075s)
FORGEL_TEST_EVENT {"duration": 0.074597, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071928, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103076, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered (0.123s)
FORGEL_TEST_EVENT {"duration": 0.122753, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open (1.170s)
FORGEL_TEST_EVENT {"duration": 1.17029, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns (3.908s)
FORGEL_TEST_EVENT {"duration": 3.907821, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current (1.000s)
FORGEL_TEST_EVENT {"duration": 1.000064, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered (0.842s)
FORGEL_TEST_EVENT {"duration": 0.842081, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen (0.930s)
FORGEL_TEST_EVENT {"duration": 0.929784, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal (1.937s)
FORGEL_TEST_EVENT {"duration": 1.937341, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport (1.956s)
FORGEL_TEST_EVENT {"duration": 1.956227, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen (2.716s)
FORGEL_TEST_EVENT {"duration": 2.716098, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal (9.162s)
FORGEL_TEST_EVENT {"duration": 9.161793, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_finish"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000715, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_start"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written
passed tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001133, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_start"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000886, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_start"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000477, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays (0.052s)
FORGEL_TEST_EVENT {"duration": 0.05248, "status": "passed", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_start"}
running tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree
passed tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree (0.095s)
FORGEL_TEST_EVENT {"duration": 0.0947, "status": "passed", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_start"}
running tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing
passed tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052355, "status": "passed", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_start"}
running tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine
passed tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063291, "status": "passed", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command (0.202s)
FORGEL_TEST_EVENT {"duration": 0.201879, "status": "passed", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065114, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_finish"}
running tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again
passed tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again (0.000s)
running tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why (0.000s)
running tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked
passed tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_finish"}
running tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_finish"}
running tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_finish"}
running tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_start"}
passed tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051823, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_finish"}
running tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_start"}
passed tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052314, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_finish"}
running tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_start"}
passed tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051957, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again
passed tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again (0.000s)
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name
passed tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name (0.000s)
FORGEL_TEST_EVENT {"duration": 9.9e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing
passed tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries
passed tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries (0.000s)
running tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards
passed tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_finish"}
running tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered
passed tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical
FORGEL_TEST_EVENT {"duration": 3.6e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart
passed tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart (0.000s)
running tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once
passed tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052129, "status": "passed", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_finish"}
running tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_start"}
passed tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053653, "status": "passed", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_finish"}
running tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_start"}
passed tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052133, "status": "passed", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_finish"}
running tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068114, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text
passed tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089604, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_finish"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053417, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_finish"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053806, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_finish"}

----------------------------------------------------------------------
Ran 258 tests in 115.547s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 258, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['python3', '-m', 'unittest', 'tests.test_work_block', 'tests.test_screen', 'tests.test_regions', 'tests.test_resize_redraw', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_live_activity', 'tests.test_in_flight_indicator', 'tests.test_prompt_echo', 'tests.test_startup_history', 'tests.test_work_as_it_moves', 'tests.test_slash'] — Verify the current test state after the previous attempt
- search_files: e2e|end-to-end|End-to-end @ . — Find any declared end-to-end entry in the repository
- search_files: block|Block @ forgel_code — Locate the two-line block implementation
- search_files: project|release|stage|task|work @ docs/engine-contract.md — Check the engine contract for reported work state fields
- read_file: forgel_code/interactive.py — Review the block composition and stage wording
- read_file: tests/test_work_block.py — Check test coverage of the block requirements
- read_file: forgel_code/interactive.py — Review how the block derives release, stage and task from reported work state
- read_file: forgel_code/interactive.py — Read the rest of work_block
- search_files: two-line|block|input window|resize @ README.md — Confirm the README describes the block truthfully
- read_file: tests/test_work_block.py — Review remaining block tests for live updates, scoping and resize
- read_file: README.md — Verify the README's description of the block is truthful and free of volatile detail
- search_files: startup_identity|bounded_history|resize_cleanup|resize_live|work_movement|screen_regions @ . — Check whether the declared real-terminal scenario list lives in this repository
- search_files: declared end-to-end|scenario @ . *.md — Look for any declared end-to-end entry in repository documents
