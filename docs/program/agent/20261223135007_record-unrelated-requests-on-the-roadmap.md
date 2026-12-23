# Agent Run: Record unrelated requests on the roadmap whenever a release is current

- Task: `20261223135007_record-unrelated-requests-on-the-roadmap`
- Status: `done`
- Repository: `main`
- Steps: 64
- Finished: 2026-12-23T15:04:49+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The routing current-release notion treats terminal statuses (released, tagged, cancelled) and the owner-stopped status as not current, while every other open status counts as current.
- Selection's active-release logic was left unchanged so a planned, not-started release remains a candidate.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 64
- Estimated input tokens (all calls): 7772172
- Provider input/output tokens: 9154416 / 38676
- Provider cache hit/miss tokens: 8973568 / 180848
- Estimated prompt at the end: 185947 tokens
- State: not needed

## Specification (`docs/program/specs/20261223135007_record-unrelated-requests-on-the-roadmap.md`)

# Task Spec: Record unrelated requests on the roadmap whenever a release is current

## Document Information

| Field | Value |
|-------|-------|
| Feature | Record unrelated requests on the roadmap whenever a release is current |
| Project | — |
| Task | `20261223135007_record-unrelated-requests-on-the-roadmap` |
| Plan | `20261223132519_all-user-message-handlers-live-inside-th` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T13:50:07+00:00 |
| Source | Plan `20261223132519_all-user-message-handlers-live-inside-th` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When an owner sends a request unrelated to the work in progress, the studio decides between recording it on the roadmap and starting work on it immediately. Today that decision follows only a release whose work has already begun, so a release that is current but has had no task started yet — and any other open state in which no step is executing at that instant — hands the unrelated request straight to sizing and planning and lets a competing release appear, although the owner's recorded answer requires the request to be recorded on the roadmap whenever any current release exists.

**Outcome:** An owner request unrelated to the current release is recorded on the roadmap as a later release in every state in which a release is current — planned and not started, running, between its tasks, with paused work, or otherwise open — with no sizing, no planning, no new release and no new task, and the current release keeps its plan, its tasks and its stage. Only when no release is current (no release at all, or only finished releases or releases the owner stopped) does the request go straight to sizing and planning, with nothing recorded on the roadmap. Unit coverage proves each current-release state and each no-current-release case, and the next-release selection stage keeps the behaviour it has today, including keeping a planned, not-started release as a candidate.

## Product Intent

The owner's live messages are an operative working tool over a running studio: while a release is current, new unrelated work is parked in order on the living roadmap instead of multiplying concurrent releases, and it is taken into work only when nothing is current. The roadmap stays the single ordered tree of later releases, and the next-release selection stage keeps deciding which candidate becomes the active release.

## User Experience

While a release is current in any state, the owner writes a new unrelated request and gets back a plain answer that it has been recorded as a later release on the roadmap and which current release it left alone; no sizing or planning starts, no new release or task appears, and the current release carries on untouched. When nothing is current, the same request is sized and planned immediately into a release and its tasks, and nothing is added to the roadmap. The roadmap lists the recorded request as a later release in the order requests were made, and the next-release selection stage still treats a planned release that has not started as a candidate for what comes next.

## Roadmap

—

## Goals

- An unrelated owner request is recorded on the roadmap whenever any release is current, in every one of its states.
- Only with no current release does an unrelated request go straight to sizing and planning, with nothing recorded on the roadmap.
- The current release's plan, tasks and stage, and every existing roadmap entry, stay untouched when a request is recorded.
- The owner's reply says what happened — recorded on the roadmap, and which current release is unaffected — and no request is lost.
- The next-release selection stage keeps the behaviour it has today, including a planned, not-started release remaining a candidate.

## Non-Goals

- Changing how the studio decides the kind of a request: answering a question, changing a task's requirements, replanning the current release and stopping a release are unchanged.
- Changing the next-release selection criteria, its candidate order, or when the selection stage runs.
- Changing roadmap editing operations (add, remove, change, move) or their duplicate, unmatched and already-started protections.
- Changing sizing, planning, task creation or publication for requests that genuinely start work.
- Adding or removing end-to-end scenarios for this behaviour; the boundary is proven by unit coverage and by the already declared scenarios.
- Any change to the interactive terminal client: it carries owner text to the studio and renders the reply, so its behaviour stays as it is.
- Adding automated checks that read documentation text; that stays forbidden.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Any current release — running, planned, paused or between its tasks — means a new unrelated owner request is recorded on the roadmap; only when no release is current is it handed straight to sizing and planning. | Recorded owner answer to the planner's question q-c0c4bc127209, option 'Recorded whenever a release is current', cited in the plan notes as binding. |
| — | A finished or stopped release is not a current release. | Plan notes reading of the same recorded owner answer to question q-c0c4bc127209. |
| — | The chat agent decides where a new request goes: an unrelated request is recorded on the roadmap while a release has work in progress, and handed to sizing and planning immediately when there is no current release. | User decision log, D-108; D-107 and D-120 record that user-message handlers live in the daemon with step-level preemption and that the chat agent performs the routing. |
| — | A next-release selection stage runs when no release is active: it inspects pending planned releases and unplanned roadmap entries and chooses by dependency-free first, direct continuation second, importance of the affected functionality third, otherwise the existing queue order. | User decision log, D-089 (recorded again as D-096). |
| — | The selection agent judges its ranking criteria only from what is already recorded for the candidates and falls back to the next criterion when one cannot be decided, with the existing queue order last; that decision does not touch the behaviour specified here. | Recorded owner answer to question q-f651bc460810, as stated in the plan notes. |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or their groups with a reset cost proportionate to the goal. | User decision log, D-122. |
| — | Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123. |

## Functional Requirements

- **FR-1**: While any current release exists — a release that is planned and not started, a run in progress, a release between its tasks with no step executing at that instant, a release whose work is paused, or any other release that is open and neither finished nor stopped by the owner — a new owner request unrelated to that release is recorded on the roadmap as a later release and is never handed to sizing or planning.
- **FR-2**: Recording such a request leaves the current release, its plan, its tasks and its stage untouched and leaves every existing roadmap entry as it was; the recorded entry carries the owner's request as the functionality of the later release and sits after the last later release on the roadmap; the owner's reply states that the request was recorded on the roadmap and names the current release it did not change.
- **FR-3**: The boundary is decided by the studio itself whenever a new request is handled, not left to the wording of an agent's answer: a request recorded this way causes no sizing step, no planning step, no new release and no new task, whichever channel carried the request and whether it was handled at once or taken up after work in progress reached a step boundary.
- **FR-4**: When no release is current — no release exists at all, or only releases that are finished or were stopped by the owner exist — a new owner request is handed straight to sizing and planning, producing a release with its tasks, and nothing about it is recorded on the roadmap; finished and stopped releases keep their own state and the roadmap stays as it was.
- **FR-5**: The next-release selection stage keeps its present behaviour: a release that is planned and not started remains a candidate when no release is active, a later release recorded from an unrelated request is an ordinary unplanned roadmap candidate, and the stage still selects nothing when there is no candidate.

## User Stories

- As the owner, I want a new unrelated request written while a release is current — even one I have only planned so far, or one that is paused or between its tasks — to be parked on the roadmap in order, so that the release I am running is not disturbed and a second release does not start alongside it.
- As the owner, I want a request written when nothing is current to be sized and planned straight away, so that idle time is not spent waiting.
- As the owner, I want the reply to say plainly that the request was recorded on the roadmap and which current release it left alone, so that I know nothing was lost or started.
- As the owner, I want the next-release selection stage to keep working as it does now, so that a release I planned and have not started is still what comes next.

## Acceptance Criteria

- **AC-1**: With a release that is planned and never started as the only release, an unrelated owner request becomes one later release on the roadmap, no sizing or planning step runs, no second release and no new task appear, and the planned release keeps its plan and its tasks.
- **AC-2**: With a running release, with a running release that sits between its tasks so no task is in progress, and with a release whose work is paused, the same request in each of those states is recorded on the roadmap, no sizing or planning step runs, and the release, its tasks and their states are unchanged.
- **AC-3**: In each of those states the owner's reply states that the request was recorded on the roadmap and names the current release; the existing roadmap entries are unchanged and the new entry carries the request's functionality after the last later release.
- **AC-4**: No sizing or planning step is invoked for a request recorded this way, whether the request reached the studio directly or was taken up after work in progress reached a step boundary while the studio was busy.
- **AC-5**: With no release recorded at all, a new owner request is sized and planned into a release with its tasks, and no roadmap entry is created for it.
- **AC-6**: With only a finished release or only a release the owner stopped, a new owner request is sized and planned and nothing is recorded on the roadmap, while the finished or stopped release keeps its own state and the roadmap stays as it was.
- **AC-7**: With a planned, not-started release and no active release, the next-release selection stage still offers that release and chooses it as it does today, and recording an unrelated request on the roadmap neither removed nor altered it.
- **AC-8**: A later release recorded from an unrelated request is offered by the next-release selection stage as an unplanned roadmap candidate like any other roadmap entry, and with no candidate the stage still selects nothing.

## Work Packages

### 1. A current release keeps new unrelated requests on the roadmap
- While any current release exists — a release that is planned and not started, a run in progress, a release between its tasks with no step executing at that instant, a release whose work is paused, or any other release that is open and neither finished nor stopped by the owner — a new owner request unrelated to that release is recorded on the roadmap as a later release and is never handed to sizing or planning.
- Recording such a request leaves the current release, its plan, its tasks and its stage untouched and leaves every existing roadmap entry as it was; the recorded entry carries the owner's request as the functionality of the later release and sits after the last later release on the roadmap; the owner's reply states that the request was recorded on the roadmap and names the current release it did not change.
- The boundary is decided by the studio itself whenever a new request is handled, not left to the wording of an agent's answer: a request recorded this way causes no sizing step, no planning step, no new release and no new task, whichever channel carried the request and whether it was handled at once or taken up after work in progress reached a step boundary.
- With a release that is planned and never started as the only release, an unrelated owner request becomes one later release on the roadmap, no sizing or planning step runs, no second release and no new task appear, and the planned release keeps its plan and its tasks.
- With a running release, with a running release that sits between its tasks so no task is in progress, and with a release whose work is paused, the same request in each of those states is recorded on the roadmap, no sizing or planning step runs, and the release, its tasks and their states are unchanged.
- In each of those states the owner's reply states that the request was recorded on the roadmap and names the current release; the existing roadmap entries are unchanged and the new entry carries the request's functionality after the last later release.
- No sizing or planning step is invoked for a request recorded this way, whether the request reached the studio directly or was taken up after work in progress reached a step boundary while the studio was busy.

### 2. With no release current the request starts work at once
- When no release is current — no release exists at all, or only releases that are finished or were stopped by the owner exist — a new owner request is handed straight to sizing and planning, producing a release with its tasks, and nothing about it is recorded on the roadmap; finished and stopped releases keep their own state and the roadmap stays as it was.
- With no release recorded at all, a new owner request is sized and planned into a release with its tasks, and no roadmap entry is created for it.
- With only a finished release or only a release the owner stopped, a new owner request is sized and planned and nothing is recorded on the roadmap, while the finished or stopped release keeps its own state and the roadmap stays as it was.

### 3. Next-release selection keeps its present behaviour
- The next-release selection stage keeps its present behaviour: a release that is planned and not started remains a candidate when no release is active, a later release recorded from an unrelated request is an ordinary unplanned roadmap candidate, and the stage still selects nothing when there is no candidate.
- With a planned, not-started release and no active release, the next-release selection stage still offers that release and chooses it as it does today, and recording an unrelated request on the roadmap neither removed nor altered it.
- A later release recorded from an unrelated request is offered by the next-release selection stage as an unplanned roadmap candidate like any other roadmap entry, and with no candidate the stage still selects nothing.

## End-to-end Scope

—

## Scope Boundaries

- The routing boundary that decides between recording an unrelated owner request on the roadmap and handing it to sizing and planning, applied whenever a release is current in any of its states.
- Unit coverage of every current-release state (planned and not started, running, between its tasks, paused work, and any other open release) and of every no-current-release case (no release at all, a finished release, a release the owner stopped).
- Preserving the recorded entry: its functionality, its place after the last later release, the untouched state of existing roadmap entries and the untouched state of the current release.
- Preserving the next-release selection stage exactly as it behaves today, including a planned, not-started release remaining a candidate.
- Keeping the declared end-to-end scenarios that exercise this boundary at their current outcomes.
- Changing how the studio decides the kind of a request: answering a question, changing a task's requirements, replanning the current release and stopping a release are unchanged.
- Changing the next-release selection criteria, its candidate order, or when the selection stage runs.
- Changing roadmap editing operations (add, remove, change, move) or their duplicate, unmatched and already-started protections.
- Changing sizing, planning, task creation or publication for requests that genuinely start work.
- Adding or removing end-to-end scenarios for this behaviour; the boundary is proven by unit coverage and by the already declared scenarios.
- Any change to the interactive terminal client: it carries owner text to the studio and renders the reply, so its behaviour stays as it is.
- Adding automated checks that read documentation text; that stays forbidden.

## Risks

- The gap is easy to close in the wrong place: widening the notion of an active release so that a planned, not-started release counts as active would also change the next-release selection stage, which must keep offering such a release as a candidate; routing and selection need separate notions of what is current.
- A release in an uncommon open state (blocked, failed, awaiting publication) is easy to miss when enumerating current states; one missed state hands the unrelated request to sizing and lets a competing release appear.
- The duplicate-name and already-started protections of roadmap editing can refuse the recording; the owner then reads that nothing was recorded while the request still waits for a place to live, so the answer must say plainly what happened and the work must not be lost.
- Recording unrelated requests while a planned release is still unstarted increases the number of roadmap candidates, so the next-release selection stage may consult its selection model in situations where it previously chose on its own; this is an expected consequence but changes what the owner sees next.
- If the owner's message arrives while the studio is busy, it is taken up after work in progress reaches a step boundary; a decision that looks only at whether a task is running rather than at whether a release is current would still start sizing in that path.
- The declared end-to-end scenarios that exercise this boundary run against the real studio, so a regression in the boundary would surface there rather than in unit coverage alone.

## Open Questions

- None.

## Assumptions

- A current release is the project's latest release that has neither reached a finished state nor been stopped by the owner; planned and not started, running, blocked, failed, awaiting publication, between tasks and paused work all count as current, while finished releases and releases the owner stopped do not.
- The entry kept for a recorded request is an ordinary later release of the product description, so the next-release selection stage treats it like any other unplanned roadmap entry.
- When the owner's requested name coincides with a later release already on the roadmap or with a release already in the release train, the existing answer explaining that nothing was recorded still applies, and no sizing or planning step runs for the request either.
- A request whose work the current release already covers, a request to change the current release, a request to change a task's requirements and a request to stop or cancel work keep their present routing and are unaffected by this boundary.
- The boundary is proved by unit coverage over each release state; the declared end-to-end scenarios that exercise it are run for this change and keep their current outcomes, because neither of them starts from a planned, not-started release.

## Related Documents

- FORGEL.md
- AGENTS.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification for the task 'Record unrelated requests on the roadmap whenever a release is current', following the recorded owner answer to question q-c0c4bc127209 and the plan ordering of this release.
- 1.1.0 — grouped requirements and acceptance criteria into three titled work packages of at most four acceptance criteria each, and restated requirements, acceptance, constraints, goals, user stories, risks and assumptions as observable behaviour without implementation detail.


## Summary

Implemented the routing boundary so an unrelated owner request is recorded on the roadmap whenever any release is current, including a planned, not-started release, running, between tasks, paused, blocked, failed or awaiting publication. Added a separate current-release notion for routing while leaving selection's active-release notion and candidate behaviour unchanged. Updated the owner-facing reply wording to name the current release and updated docs/engine-behaviour.md to describe the behavior. Added unit coverage for current-release states, free-text and kept-message paths, refused duplicates, no-current-release cases (none, finished, stopped), and next-release selection behaviour.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/chat.py`
- `src/forgel/selection.py`
- `tests/test_current_release_roadmap_routing.py`

## Commands

- `["python3", "-m", "unittest", "-v", "tests.test_current_release_roadmap_routing"]` → exit 1
- `["python3", "-m", "unittest", "-v", "tests.test_current_release_roadmap_routing"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "tests.test_chat_router", "tests.test_confined_replan"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap"]` → exit 0
- `["git", "diff", "--", "src/forgel/chat.py", "src/forgel/selection.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/chat.py", "src/forgel/selection.py", "tests/test_current_release_roadmap_routing.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_current_release_roadmap_routing"]` → exit 0

## Final Test Output

```
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_free_text_request_is_recorded_and_routed_by_the_studio
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_free_text_request_is_recorded_and_routed_by_the_studio", "type": "test_start"}
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_free_text_request_is_recorded_and_routed_by_the_studio (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048395, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_free_text_request_is_recorded_and_routed_by_the_studio", "type": "test_finish"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_kept_message_taken_up_at_a_boundary_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_kept_message_taken_up_at_a_boundary_is_recorded", "type": "test_start"}
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_kept_message_taken_up_at_a_boundary_is_recorded (0.048s)
FORGEL_TEST_EVENT {"duration": 0.047924, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_kept_message_taken_up_at_a_boundary_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_records_the_request", "type": "test_start"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_records_the_request
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_records_the_request (0.016s)
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_stays_a_selection_candidate
FORGEL_TEST_EVENT {"duration": 0.015643, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_records_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_stays_a_selection_candidate", "type": "test_start"}
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_stays_a_selection_candidate (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014212, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_stays_a_selection_candidate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_recorded_request_is_an_unplanned_roadmap_candidate", "type": "test_start"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_recorded_request_is_an_unplanned_roadmap_candidate
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_recorded_request_is_an_unplanned_roadmap_candidate (0.013s)
FORGEL_TEST_EVENT {"duration": 0.01343, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_recorded_request_is_an_unplanned_roadmap_candidate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_refused_duplicate_recording_neither_plans_nor_changes_anything", "type": "test_start"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_refused_duplicate_recording_neither_plans_nor_changes_anything
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_refused_duplicate_recording_neither_plans_nor_changes_anything (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013022, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_refused_duplicate_recording_neither_plans_nor_changes_anything", "type": "test_finish"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_running_between_tasks_and_paused_releases_record_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_running_between_tasks_and_paused_releases_record_the_request", "type": "test_start"}
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_running_between_tasks_and_paused_releases_record_the_request (0.067s)
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_selection_chooses_nothing_when_no_candidate_exists
FORGEL_TEST_EVENT {"duration": 0.066663, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_running_between_tasks_and_paused_releases_record_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_selection_chooses_nothing_when_no_candidate_exists", "type": "test_start"}
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_selection_chooses_nothing_when_no_candidate_exists (0.010s)
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_no_release_at_all_the_request_starts_planning
FORGEL_TEST_EVENT {"duration": 0.01028, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_selection_chooses_nothing_when_no_candidate_exists", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_no_release_at_all_the_request_starts_planning", "type": "test_start"}
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_no_release_at_all_the_request_starts_planning (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010242, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_no_release_at_all_the_request_starts_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_only_finished_or_stopped_releases_the_request_starts_planning", "type": "test_start"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_only_finished_or_stopped_releases_the_request_starts_planning
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_only_finished_or_stopped_releases_the_request_starts_planning (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035445, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_only_finished_or_stopped_releases_the_request_starts_planning", "type": "test_finish"}

----------------------------------------------------------------------
Ran 10 tests in 0.276s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 10, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: record.*roadmap|roadmap.*record @ src/forgel
- search_files: roadmap @ src/forgel
- search_files: active_release|current release|replan|record_unrelated|later release @ src/forgel
- read_file: src/forgel/chat.py
- search_files: def active_release|STOPPED_RELEASE_STATUS|finished|status @ src/forgel/selection.py
- read_file: src/forgel/selection.py
- read_file: src/forgel/chat.py
- search_files: TERMINAL_RELEASE_STATUSES|STOPPED_RELEASE_STATUS|STATUSES @ src/forgel/release_train.py
- search_files: Stop|stopped|cancelled|completed|released|failed|blocked|awaiting|paused|planned|running @ src/forgel/release_train.py
- search_files: STOPPED_RELEASE_STATUS|active_release @ src/forgel
- read_file: src/forgel/release_train.py
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/control_flow.py
- search_files: release\["status"\] =|status = " @ src/forgel/release_train.py
- search_files: awaiting|publishing|published|status.*paused|release.*paused @ src/forgel
- search_files: release_selection|active_release|current_release @ tests
- search_files: Recorded the request as a later release|roadmap.*active|later release.*roadmap|recorded on the roadmap|roadmap.*unrelated|unrelated.*roadmap @ tests
- search_files: def test_.*(plan|roadmap|unrelated|chat).* @ tests
- read_file: tests/test_owner_message_interruption.py
- read_file: tests/test_chat_router.py
- read_file: tests/test_next_release_selection.py
- read_file: src/forgel/chat.py
- search_files: def handle|_execute_action|plan_action|action == "plan"|roadmap @ src/forgel/chat.py
- search_files: message|preempt|pending|chat @ src/forgel/daemon.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/daemon.py
- read_file: tests/test_confined_replan.py
- search_files: def list_releases|def load_release|def save_release @ src/forgel/release_train.py
- search_files: _current_release|current_release @ src/forgel
- read_file: src/forgel/release_train.py
- read_file: src/forgel/work_state.py
- read_file: tests/test_confined_replan.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- search_files: plan_project\( @ src/forgel
- search_files: edit_roadmap\( @ src/forgel
- search_files: def _plan|/plan|plan_command|cmd_plan @ src/forgel
- read_file: src/forgel/cli.py
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/runtime_ops.py
- search_files: CommandRouter|\.handle\( @ src/forgel
- search_files: forgel.*plan|plan_project|active_release @ tests
- read_file: src/forgel/client_cli.py
- search_files: def cmd_plan|"plan"|client_cli|forward @ src/forgel/cli.py
- search_files: def say|def plan|command @ src/forgel/client_cli.py
- read_file: src/forgel/cli.py
- search_files: client_cli\.|def main|add_parser\("plan"|set_defaults\(func=plan|set_defaults\(func=cmd_plan @ src/forgel
- search_files: def scenario|plan @ src/forgel/scenario.py
- read_file: src/forgel/entry.py
- read_file: src/forgel/client.py
- search_files: def capture_result|def say|forward|operation @ src/forgel/client_cli.py
- search_files: cmd_plan|client_cli\.plan|forgel.*plan|"plan" @ tests
- search_files: should_forward|CLIENT_OPERATIONS|plan @ src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- search_files: "plan"|operation.*plan|client_cli|execute\( @ src/forgel/forwarding.py
- read_file: tests/test_client.py
- search_files: cmd_plan|cli\.cmd_plan|plan_project @ tests/test_cli.py
- search_files: def test_.*plan @ tests/test_cli.py
- search_files: 20261223135007|Record unrelated requests|current release|roadmap @ docs/program
- search_files: plan_project|roadmap|unrelated @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- search_files: Recorded the request|is unchanged|active release|current release @ tests
- search_files: Recorded the request|recorded.*roadmap|the active release @ src/forgel/locales
- read_file: src/forgel/product.py
- search_files: _started_releases @ src/forgel
- search_files: plan|OPERATIONS|operation == @ src/forgel/daemon_api.py
- search_files: api_requests|operation ==|"plan"|client_cli\( @ src/forgel/api_requests.py
- search_files: plan @ src/forgel/program_api.py
- read_file: src/forgel/daemon_api.py
- read_file: src/forgel/daemon_api.py
- search_files: client_cli|entry\.execute|plan\(|_plan|handle_request|def perform|def execute @ src/forgel/daemon_api.py
- search_files: daemon_api\.|perform|execute|argv_from|arguments_for @ src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: tests/test_chat_router.py
- read_file: tests/test_owner_message_interruption.py
- read_file: tests/test_next_release_selection.py
- read_file: tests/test_chat_router.py
- search_files: user messages|owner message|unrelated|roadmap @ docs/program
- list_files — Find the plan referenced by the spec for context on this task
- read_file: .forgelpaths
- search_files: 20261223135007|all-user-message-handlers @ docs
- list_files
- read_file: tests/test_chat_router.py
- search_files: class ScriptedModelClient|def complete|answers_local @ src/forgel/model.py
- read_file: src/forgel/release_train.py
- search_files: task_pause|status="paused"|"paused" @ src/forgel
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/tasks.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- edit_file: src/forgel/selection.py — Import the stopped-release status for the routing current-release check.
- edit_file: src/forgel/selection.py — Add a routing-side current-release notion that includes planned-not-started releases without changing selection's active-release notion.
- edit_file: src/forgel/chat.py — Remove the now-unused stopped status import from chat.
- edit_file: src/forgel/chat.py — Route new requests to the roadmap whenever any release is current, not only when one is active.
- read_file: src/forgel/outcome.py
- search_files: current_release|active_release @ src/forgel
- search_files: def _commit|def save\(|def load\( @ src/forgel/product.py
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- search_files: def commit_control @ src/forgel/tasks.py
- read_file: src/forgel/tasks.py
- search_files: def create_project @ src/forgel/projects.py
- read_file: src/forgel/projects.py
- read_file: src/forgel/projects.py
- search_files: def new_project_id @ src/forgel/ledger.py
- read_file: src/forgel/ledger.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/pending.py
- write_file: tests/test_current_release_roadmap_routing.py — Add unit tests for the current-release routing boundary, no-current cases, kept messages, and selection behaviour.
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_current_release_roadmap_routing'] — Run the new unit tests to verify the routing boundary across states.
- edit_file: tests/test_current_release_roadmap_routing.py — Fix the test helper argument so a done task status is passed as a one-item tuple.
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_current_release_roadmap_routing'] — Re-run the new tests after fixing the helper.
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', 'tests.test_chat_router', 'tests.test_confined_replan'] — Check the affected existing selection, router and current-release tests still pass.
- run: ['python3', '-m', 'unittest', 'tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap'] — Confirm the existing daemon preemption roadmap scenario still passes.
- bash: git diff -- src/forgel/chat.py src/forgel/selection.py docs/program/specs/20261223135007_record-unrelated-requests-on-the-roadmap.md 2>/dev/null | head -200 — Review the final diff of product code changes.
- run: ['git', 'diff', '--', 'src/forgel/chat.py', 'src/forgel/selection.py'] — Review the exact product-code diff before finishing.
- search_files: unrelated|roadmap @ docs
- search_files: unrelated|roadmap.*active|active release @ README.md
- read_file: docs/engine-behaviour.md
- search_files: while a release has work in progress|while an active release|when no release is active|active release is recorded @ .
- search_files: no active release|has work in progress|current release @ README.md
- edit_file: docs/engine-behaviour.md — Update the behavior description to match recording requests whenever a release is current.
- edit_file: docs/engine-behaviour.md — Keep the acceptance summary in sync with the updated behavior description.
- search_files: ^lint:|^test:|ruff|flake8|black @ Makefile
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/chat.py', 'src/forgel/selection.py', 'tests/test_current_release_roadmap_routing.py'] — Verify the changed Python files compile cleanly.
- read_file: Makefile
